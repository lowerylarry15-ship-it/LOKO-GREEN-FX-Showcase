[Overview](../README.md) / Verification and roadmap · [Security](security.md) · [AI experiment](ai-data.md)

# Which version passed which checks?

I keep three records separate for every change. A source inventory says what exists. A run report says what executed. A release decision governs what can happen next.

## Results by scope

| Snapshot | Recorded result | How I interpret it |
|---|---|---|
| 1 Nov 2026 · combined isolated build | **2,246 backend tests passed**, 99 passing subtests, eight skipped on the host | Subtests stay separate. The host result alone left database coverage open. |
| Same review · isolated Linux database | **8 TimescaleDB tests passed** | A separate run supplied the missing database evidence. |
| Same review · browser application | **695 frontend tests passed**, zero failures, build passed | A separate simulated browser fixture recorded seven interaction and layout checks. |
| 1 Nov 2026 · focused Linux/PyTorch exercise | **82 tests and 9 subtests passed** | Focused learning and replay checks may overlap other suites. [Read the experiment](ai-data.md). |
| 5 Dec 2026 · later unified integration | **135 cases prepared**, including 22 new request-binding cases | A manifest identifies expected cases. Independent execution is still pending. |

**No combined pass total.** The jobs differ in revision, platform and scope. These figures come from historical reports. They are neither current coverage percentages nor evidence of returns.

<details>
<summary><strong>How the results were reconciled</strong></summary>

- The isolated backend summary and completion log agree on the pass count. The log records the skipped cases and separate subtests.
- The database integration log records the separate pass count. The combined verification report links those checks to the host skips.
- The frontend runner summary records test totals and failures. The browser report identifies its simulated fixture.
- The focused verification report distinguishes feedback acceptance, numerical update and process restart. The follow-up evaluation compares loaded and fresh-agent outputs.
- The later manifest lists ten groups totaling 135 expected cases. The corresponding integration review designates the revision as source-only.

The underlying reports remain private because raw automation output can contain environment details. The figures are project records, not a third-party certification.

</details>

## From issue to candidate

I use Git history to connect symptoms to changes and regression cases. Examples include revalidating long-lived WebSocket sessions, bounding feature exports, preserving event timestamps, handling adverse gaps in replay and checking database readiness. A later integration candidate addressed request changes across asynchronous waits.

| Stage | Engineering practice | What can stop progression |
|---|---|---|
| Reproduce | Narrow the symptom and preserve a baseline or fixture. | A missing input or ambiguous expected result |
| Implement | Review a scoped change with positive and negative cases. | An unexpected change outside the intended scope |
| Verify | Use Python tests, Vitest, Playwright and database-specific checks where applicable. | Missing, skipped or contradictory results |
| Package | Check candidate separation, migration behavior, container health and build provenance. | A failed readiness check or unverified recovery path |
| Decide | Review evidence for the exact revision and retain rollback material. | An unmet release condition or missing authorization |

The project defines GitHub Actions workflows for test and build checks. PowerShell coordinates tasks such as candidate preparation and browser checks. Python handles tasks including database verification, data export and result analysis. Workflow definitions alone cannot show that a particular release ran successfully.

## Automation case study · An invalid input consumed a run

An early transfer procedure rejected a lowercase drive letter after consuming a single-use attempt. I moved trim, validation and case normalization ahead of dispatch. Invalid input can now be corrected before any device access. Once dispatch begins, the single-use rule still applies.

In a subsequent read-only integrity check, two files totaling **8,342 bytes** matched their expected hashes on both passes. The owner-operated receipt recorded **five opened and five closed handles** and **1,374.7981 ms** through console acknowledgement. The timer measures elapsed time. It cannot force an operation to terminate. This was a file-integrity check, separate from application validation.

## Roadmap in dependency order

1. **Immediate:** finish separately approved local staging and isolation work, then run one narrowly scoped synthetic smoke case against the intended revision.
2. **Validation:** expand to the approved regression groups only after the first result is reconciled. Resolve outstanding safety checks and independent-host recovery evidence.
3. **Deferred research:** evaluate adaptive weighting, challenger comparisons and advisory supervision only under a separate research decision. Keep promotion and release under human control.

The application remains an unreleased prototype. No deployment, live trading, autonomous learning or model promotion follows from these results.
