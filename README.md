# LOKO GREEN FX

**Independent developer and project owner · Full-stack engineering, security and machine learning**

LOKO GREEN FX is an unreleased foreign exchange analytics platform. I built a React dashboard and Python services to stream market data, explain model assessments and review simulated decisions. One question guided the design. **What evidence should the system require before allowing an action?**

I defined the requirements, investigated failures, ran verification procedures and made release decisions. I used ChatGPT and OpenAI Codex to help design, write and review code.

![Python, FastAPI, React, JavaScript, PostgreSQL, Redis, Docker, PyTorch and PowerShell](assets/stack.svg)

[System design](docs/system.md) · [Security & recovery](docs/security.md) · [AI & data](docs/ai-data.md) · [Verification](docs/verification.md) · [Gallery](docs/gallery.md) · [Code samples](examples/README.md)

[![Illustration showing where synthetic observations end and hypothetical paths begin](assets/observations.svg)](docs/gallery.md)

*Original illustration with invented samples. The chart separates recorded observations from hypothetical paths. [Explore the gallery →](docs/gallery.md)*

## Three engineering results

| Problem | What I built | Evidence |
|---|---|---|
| A current balance could be mistaken for a start-of-day valuation. | A policy workflow that blocks new risk when the required opening evidence is missing, with an explanation for the operator. | [Seven simulated browser checks](docs/security.md) in the isolated integration review. |
| A training log could say “updated” even if the next process loaded stale state. | A synthetic learning exercise that checked parameters, checkpoint recovery and replay state. | [130 synthetic cases, one CPU optimizer update and a fresh-process restore](docs/ai-data.md). |
| A large passing suite could hide untested dependencies. | Separate application, database and browser checks with results tied to each revision. | [2,246 backend and 695 frontend passes](docs/verification.md) in a historical isolated build. Eight database tests skipped on the host passed separately. |

## How it fits together

```mermaid
flowchart LR
    Feeds["Market and economic data"] --> API["Python / FastAPI"]
    UI["React dashboard"] <-->|"HTTP and WebSocket"| API
    API <--> Store["SQLite and TimescaleDB"]
    API <--> Cache["Redis"]
    API <-->|"Advisory context"| AI["Gemini"]
    Store --> Review["Historical review and paper research"]
    Review -.-> ML["Isolated PyTorch experiments"]
```

This is a logical view of the prototype. The research path ends at evaluation. Model output cannot confer release approval.

<details>
<summary><strong>Hiring guide · Where to look by role</strong></summary>

| Role | Relevant work |
|---|---|
| Cybersecurity Analyst | [Tracing stale sessions, missing evidence and correlated events](docs/security.md) |
| Security Engineer | [Session-bound controls, authorization checks and negative tests](docs/security.md) |
| Systems Engineer | [Service dependencies, backpressure and failure isolation](docs/system.md) |
| Cloud Engineer | [Container portability, storage boundaries and optional object-storage replication](docs/security.md) |
| DevOps Engineer | [Candidate environments, CI gates and rollback planning](docs/verification.md) |
| Automation Engineer | [Python data checks and PowerShell artifact reconciliation](examples/README.md) |
| Software Developer | [React views, asynchronous APIs and durable review records](docs/system.md) |
| AI Integration Engineer | [Advisory API integration and reproducible model experiments](docs/ai-data.md) |
| IT Support Engineer | [Operator guidance, status interpretation and incident triage](docs/gallery.md) |

</details>

## Current boundary

The application repository is private. This portfolio contains original illustrations, engineering notes and independently written examples. Historical results apply to the builds identified in the [verification notes and roadmap](docs/verification.md). The current integration still requires isolated validation. Production deployment, learning activation and live trading remain on hold.
