[Overview](../README.md) / Security and recovery · [System](system.md) · [Verification](verification.md)

# How I handle missing evidence

The most instructive failure in this project was a valid number with the wrong meaning. The system could observe a current account valuation. A daily risk policy needed a valuation anchored to the beginning of a particular UTC day. Substituting one for the other would make the policy depend on when the user opened the dashboard.

## Case study · A missing opening valuation

I separated **collection** from **permission**. A read-only observation can help an operator investigate a problem. The policy still requires evidence for the correct account, environment, currency and time boundary before it can allow new risk.

```mermaid
flowchart TD
    A["Request that adds exposure"] --> B{"Authorized user and correct scope?"}
    B -->|No| X["Block and explain"]
    B -->|Yes| C{"Verified opening evidence for this day?"}
    C -->|No| X
    C -->|Yes| D["Evaluate remaining limits"]
    D --> E["Return policy result for review"]
```

The isolated UI showed the missing evidence and required an audit reason for policy edits. Separately authorized reductions, closes and cancellations have their own checks. The historical integration review recorded **seven browser checks** with a simulated API. A genuine authenticated opening valuation remained a release dependency.

[See the illustrated decision](../assets/policy.svg)

## Controls and verification questions

| Failure mode | Control represented in the project | Question I use in review |
|---|---|---|
| A stale socket keeps receiving data | Periodic session revalidation and closure on expiry | Does revocation take effect on an already open connection? |
| A browser sends a forged state change | Session-bound CSRF validation for protected cookie-authenticated requests | Do tampered values fail and do legitimate session transitions still work? |
| A user requests another user's decision history | Server-side ownership checks and separate administrator permissions | Can a non-administrator read a trace outside their scope? |
| A request changes while work is queued | A later integration candidate binds the original request context across asynchronous waits | Does a changed request fail before an external side effect? This revision awaits independent execution. |
| An incident spans several services | Validated request IDs, structured logs and event correlation | Can I follow one request without recording credentials or accepting log-control characters? |
| An unsafe change reaches a release branch | Credential scanning and candidate gates in the delivery workflow | What evidence was checked, which revision was evaluated and what was skipped? |

The controls have different evidence levels. Source review and a historical test result do not certify the current deployment.

## Incident triage

| Symptom | First distinction | Safe next action |
|---|---|---|
| Connected dashboard, stale price | Last valid quote versus last heartbeat and market session | Check source freshness and stream state before treating cached data as current. |
| Repeated sign-in prompts | Session expiry versus a connection failure | Review session lifecycle and request correlation. Keep authorization checks in place. |
| Database readiness warning | Failed probe versus delayed aggregates or an expected market closure | Compare database job health with source timestamps. Preserve the incident record. |
| Review export failed | Incomplete candidate output versus last verified export | Retain the known-good artifact and investigate the failed batch. |

## Recovery engineering

The SQLite backup service supports online copying, integrity checks, compression, checksums and verification by restoring a compressed copy. The scheduler handles missed runs and retention windows. A separate TimescaleDB workflow exercises dump restoration and required schema checks in an isolated environment.

I treat three claims separately.

1. **The bytes arrived intact.** Compare a trusted digest with the artifact.
2. **The database is usable.** Restore away from the original, check integrity and inspect required objects.
3. **The service can recover on another host.** Demonstrate the dependencies, application behavior and recovery objectives end to end.

The first two have tooling and regression coverage. Independent-host recovery remains open. The project includes optional S3 replication code, but this portfolio claims no operating cloud deployment, audited disaster-recovery exercise, recovery time or recovery point guarantee.

<details>
<summary><strong>What this portfolio includes</strong></summary>

The portfolio uses original illustrations, logical diagrams and purpose-built code samples. It excludes real account records, operational addresses, credentials, private deployment settings, executable strategies and model artifacts. The [examples](../examples/README.md) use invented observations and in-memory data.

</details>
