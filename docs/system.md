[Overview](../README.md) / System design · [Security](security.md) · [Data and AI](ai-data.md) · [Verification](verification.md)

# From a market feed to a reviewable decision

The interface has two jobs that pull the system in different directions. A chart should show the latest available price promptly. A review several days later needs the original observations, timestamps and decision context. I separated the display path from the persistence and review paths.

## The application surface

| User task | Interface | Engineering concern |
|---|---|---|
| Inspect a market | Candles, timeframes, moving averages and anchored VWAP | Keep the displayed instrument, interval and quote freshness aligned. |
| Understand an assessment | Advisory panel, decision ledger and trace inspector | Show the available context and preserve the distinction between an opinion and a measured outcome. |
| Review an earlier decision | Journal, archived snapshots and post-trade review | Scope records to the correct account and preserve what was known at the time. |
| Manage a policy | Administration form and audit reason | Keep restrictions authoritative on the server even if the browser state becomes stale. |
| Understand a blocked action | Searchable help, guided examples and status explanations | Give the operator a safe next step. |

These are prototype capabilities. The [gallery](gallery.md) illustrates the decisions behind selected views using invented examples.

## Case study · A slow consumer and a fast feed

An upstream heartbeat can arrive without a price change. A network read can also end in the middle of a message. Treating every read as a quote would make the chart unreliable and make failures hard to diagnose.

```mermaid
flowchart TD
    O["OANDA price stream"] --> L["Reassemble complete messages"]
    L --> H["Heartbeat and freshness tracking"]
    L --> V["Validate price events"]
    V --> R["Redis event distribution"]
    R --> W["WebSocket delivery"]
    W --> B["React state and charts"]
    V --> Q["Bounded persistence queue"]
    Q --> T["Batch writer"]
    T --> DB["Time-series storage"]
    DB --> A["Historical queries and review"]
```

I separated connection health from price publication. The reader recognizes heartbeats, validates price messages and monitors silence. A bounded queue keeps persistence work off the stream reader. The writer batches updates, and the dashboard can consume a more recent price without rendering every intermediate event.

**Trade-off.** A bounded queue can drop work when consumers fall behind. Drop counters and persistence failures matter even when the screen is moving. I would investigate freshness, queue pressure and write errors together before relying on a historical interval.

<details>
<summary><strong>Concrete failure cases represented in the test source</strong></summary>

| Input or condition | Expected behavior |
|---|---|
| A message split across network reads | Reassemble it before processing. |
| A heartbeat without a quote | Update connection health without publishing a price. |
| A silent stream | Detect the timeout and recycle the connection. |
| Multiple simultaneous readiness requests | Share a database readiness probe. |
| A closed market | Distinguish the expected quiet period from a stale source during an active session. |
| A user changes instruments | Keep quote state scoped to the selected instrument. |

These are test intentions. Per-build results are reported separately in [Verification](verification.md).

</details>

## Stack and service boundaries

| Layer | Technologies in the project | Responsibility |
|---|---|---|
| Browser | React, JavaScript, Vite, Zustand, Tailwind CSS, Lightweight Charts | Component state, historical charting and user workflows |
| HTTP and streaming | NGINX, FastAPI, Uvicorn, Pydantic, WebSockets | Reverse proxy, request validation, session checks and streaming updates |
| Storage | SQLite, PostgreSQL with TimescaleDB, SQLAlchemy, Alembic | Application records, time-series workloads and schema evolution |
| Coordination | Redis and asynchronous Python workers | Shared events, cached results and background work |
| Analysis | NumPy, pandas, PyArrow, PyTorch | Data preparation, Parquet export and isolated experiments |
| Delivery | Docker Compose, GitHub Actions, PowerShell, Python | Service definitions, candidate checks, automation and recovery tooling |

## External interfaces

- **OANDA** supplies pricing and candle interfaces. The project also contains account and practice integration paths. This portfolio does not connect to a broker.
- **FRED** supplies economic series. Python jobs align dated yield observations with feature records. A missing series limits the available context.
- **Google Gemini** provides advisory text through the backend. Freshness, caching and failure handling are part of the integration.
- **The browser** uses application APIs for snapshots and user actions, and WebSockets for changing state. The backend remains responsible for permissions.

## Operating the stack

The Compose definitions separate browser delivery, API work, database services, training workers and backup jobs. Candidate services support validation away from the primary workspace. NGINX forwards WebSocket upgrades and a request identifier. Log rotation and health checks make failures easier to investigate.

A useful support distinction is whether a user has a disconnected socket, an expired session, an old quote or a delayed database writer. Each produces a different recovery action. [See the triage guide](security.md).
