[Overview](../README.md) / AI and data · [System](system.md) · [Validation record](verification.md)

# What counts as a learning result?

A database row marked “updated” was too weak a test for my learning pipeline. I wanted to know whether an optimizer actually changed the model, whether the checkpoint could be restored, and whether a fresh process could reproduce the result.

## The evidence chain

| Question | Historical isolated evidence | Limit |
|---|---|---|
| Did feedback reach the queue? | 130 synthetic cases passed strict validation and were admitted without duplicate claims. | Synthetic fixtures do not establish the quality of real labels. |
| Did training change anything? | A CPU PyTorch Deep Q-Network (DQN) optimizer update at transition 130 produced finite loss and changed the weight digest. | A parameter change says nothing about improvement. |
| Could the process restart? | A fresh process restored the trained weights and 130 replay transitions. | Restoring a file does not establish adoption by a serving system. |
| Did the restored model behave consistently? | A follow-up isolated forward pass reproduced the loaded agent's action values with a fresh agent. | Action values are not calibrated probabilities. |

The November 2026 experiment establishes a reproducible software path. It leaves production learning, model quality, publication and financial performance unverified.

## Three different uses of AI

**In the product.** The backend integrates Google Gemini for advisory context. The integration includes freshness checks, cache keys scoped to the analysis context and handling for unavailable responses. A missing advisory is a state the interface must handle. An advisory is never sufficient authorization for a consequential action.

**In research.** The project contains artificial neural network (ANN) evaluation and DQN replay experiments. I track the difference between a prediction, an independently observed outcome and a subsequent training event. A prediction cannot supply its own ground truth.

**In development.** I used ChatGPT and Codex to explore designs, draft changes, analyze failures and prepare focused tests. I specified constraints, reviewed generated changes, reconciled evidence and decided what could advance. Automated generation and human review both contributed to the codebase.

## Building a historical dataset

1. **Normalize observations.** Preserve event timestamps, distinguish heartbeats from prices and associate each record with its instrument and interval.
2. **Construct useful views.** Store time-series observations, aggregate intervals and align contextual economic series. A quiet source and a delayed storage job require different diagnoses.
3. **Export in bounded batches.** Write Parquet incrementally and publish a completed candidate as a unit. The regression suite includes a failure in a later batch to check that the previous export survives.
4. **Respect time order.** The project includes chronological data loading, walk-forward checks and adverse opening-gap cases. Evaluation must specify which information was available when the decision was made.

### A numerical edge case

An independent check of ANN probabilities exposed a disagreement about how close a total had to be to one. Combining a library's relative tolerance with an absolute tolerance admitted values that a stricter reference check rejected. The isolated work documented the discrepancy and a subsequent correction. Any later revision needs its own regression evidence.

### What I would require before comparing models

Freeze the baseline and candidate, reserve an untouched time period, record data gaps and costs, and include unsuccessful trials. Report sample size, uncertainty, calibration and downside alongside outcome metrics. Track performance prospectively in an isolated paper environment before discussing promotion. These are evaluation requirements, not a claim that a model has passed them.

[See a standalone time-order check](../examples/README.md) · [Review the test scope](verification.md)
