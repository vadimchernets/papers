# Weakly Discriminative, Not Repaired by Profile Injection, and Manipulable: Self-Confidence in LLM Evaluation

**Vadym Chernets**, Independent Researcher · ORCID [0009-0007-4845-3163](https://orcid.org/0009-0007-4845-3163)

*Accepted as a poster at the NeurIPS 2026 workshop "TAE (Trust-AI-Eval): Can We Trust AI Evaluation?", Sydney, December 2026. The workshop is non-archival.*

Evaluation pipelines increasingly consume a model's own stated confidence as a trust signal: a judge-reliability weight, an abstention trigger, or a self-reported competence profile. We test whether that signal earns the weight, using a pre-registered, protocol-frozen collection (16 models, one API model from each of nine providers plus seven local open-weights; 22,248 graded answers at temperature zero with stated 0–100 confidence). Four findings. (1) Overconfidence is consistent across all sixteen evaluated models: typical stated confidence sits at 85–95 for seven of nine API models while those seven span 16.5–66.5% accuracy, and 60.1% of the nine API models' answers stated with confidence ≥80 are wrong; in a companion collection with one flagship per laboratory (5 August 2026 snapshot) the rate is still 46.6%. (2) Self-confidence is weakly discriminative: its AUROC for predicting the model's own correctness spans 0.532–0.788 and sits below 0.62 for six of nine models. (3) A panel of blindly elicited models reaches AUROC 0.832 where self-assessment gives 0.545 (Δ +0.287, 95% CI [+0.265, +0.309]); under a stricter label-free recoding of panel agreement the panel still leads (0.775 vs. 0.545). (4) Injecting the model's own measured per-domain accuracy profile did not demonstrably improve discrimination on the one confirmatory rung of a placebo-controlled single-vendor ladder (ΔAUROC +0.041, Holm-adjusted p = 0.085), while the same injection channel is causally manipulable: a false profile drove an exploratory rung's self-assessment AUROC to chance level (0.474) and, once items are topic-labeled, degraded calibration in four of five local models (16 probes each, exploratory). Separately, on SimpleQA (a public benchmark the stronger model may have seen), requiring blind agreement between two flagships (gpt-5.6-sol, claude-fable-5; 5 August 2026 snapshot) lowers their confident-failure rates from 4.6% to 1.9% and from 10.3% to 2.8% of confident answers, at 69.6% coverage (post hoc). We conclude that self-assessed confidence, as currently elicited, is a target for measurement, not an input to trust: harnesses that ingest self-reported competence inherit an unauthenticated input channel. Each clause of the title carries its own grade of evidence, labeled throughout. Weakly discriminative is confirmatory across the nine API models (overconfidence across all sixteen), not repaired by profile injection rests on one confirmatory rung on one vendor family, and manipulable is exploratory, with the causal direction shown on matched items. The scope is verbalized integer confidence in open-form factual recall. Judge-style self-assessment, where a model rates another model's answer, is a separate task.

## Where this paper lives

| | |
|---|---|
| **Archived, citable** | [github.com/vadimchernets/papers/tree/main/self-confidence-evaluation](https://github.com/vadimchernets/papers/tree/main/self-confidence-evaluation) (concept DOI, always the latest version) |
| **Full text here** | [paper.md](paper.md) |
| **PDF here** | [self-confidence-evaluation.pdf](self-confidence-evaluation.pdf) |
| **Pre-registration and replication package** | [osf.io/4y9dv](https://osf.io/4y9dv) |

The workshop does not publish proceedings, so the copy in this repository is the citable version. Cite it.

## Accepted at NeurIPS 2026 workshop

Accepted (poster) at NeurIPS 2026 Workshop “Can We Trust AI Evaluation? Robustness, Causality, and Risk in Modern AI Assessment” (TAE).

- [NeurIPS page](https://neurips.cc/virtual/2026/178299)
- [OpenReview](https://openreview.net/forum?id=OyuZAAtv2q)
- [OpenReview profile](https://openreview.net/profile?id=~Vadym_Chernets1)

## The companion paper

[*Verification Theater: Measured Failure Modes of AI Verifier Panels*](../verification-theater) rests on the same frozen registration and blind collection. It measures the failure regimes of the panel-based alternative that this paper points to.

## Code in this folder

`oracle_auroc.py` reproduces the oracle-ceiling numbers in Section 5 (standard library only). The per-item scored rows it reads are in `data/` (four subjects, one row per item, arm and replicate). Run: `python3 oracle_auroc.py data`.

## Code (reference implementation)

An open-source reference implementation of cross-lab verification on a smartphone (ChatGPT and Claude side by side; no server, no API key): [github.com/vadimchernets/poly-duo](https://github.com/vadimchernets/poly-duo) · [polyhelper.ai/duo/](https://polyhelper.ai/duo/). Its modes are not evaluated in the paper.

## Keywords

LLM confidence; verbalized confidence; calibration; discrimination; AUROC; AI evaluation; self-assessment; profile injection; preregistration

## Licence

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
