[Overview](../README.md) / Feature gallery · [System](system.md) · [Security](security.md)

# Decisions behind the interface

These original illustrations explain four design choices in LOKO GREEN FX. They use invented data and labels. The [validation record](verification.md) describes the work that ran in isolation.

## 01 · Can I tell where the data stops?

![A synthetic series ends at a dotted line. Two dashed paths represent possible scenarios.](../assets/observations.svg)

A historical view can look current long after its source has stopped updating. The chart identifies the last recorded observation and labels conditional scenarios separately. In this illustration, the solid line ends at the last sample. Neither dashed path is measured data.

## 02 · Why is the request blocked?

![A current value is available, the opening value is unverified and the request remains blocked.](../assets/policy.svg)

The policy needs evidence tied to the start of the day. A value observed now cannot establish that earlier state. The interface explains the missing evidence so the operator knows what to investigate. [Read the case study](security.md).

## 03 · What should I check next?

![Support choices for stale data, a blocked action and a lost connection.](../assets/triage.svg)

The help view organizes guidance by the user's task. For example, a stale price calls for a freshness check. A blocked action calls for a review of the policy reason. Reconnecting the browser would not establish permission.

<details>
<summary><strong>04 · Does a complete checklist authorize an action?</strong></summary>

![A complete checklist alongside a pending server permission.](../assets/checklist.svg)

A mobile help exercise asks the user to distinguish plan completion from server approval. A person can complete every field while a required permission is still pending. The guide explains the distinction before presenting the next step.

</details>

[Back to the project summary](../README.md)
