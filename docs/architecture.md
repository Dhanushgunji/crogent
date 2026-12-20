# How Crogent checks an action

The agent performs the action through its usual tools. It sends Crogent a claim, an action name and the checks to run. The verification service reads the configured sources independently.

```mermaid
flowchart TD
    A[Agent] -->|Places order| B[Shop]
    A -->|Records claim| C[Python SDK]
    C -->|Claim and check definitions| D[Verification service]
    D -->|Looks up order| B
    D -->|Checks receipt and tracking link| E[Files and APIs]
    D -->|Checks payment or refund| F[Payment provider]
    D --> G[Run and evidence]
    G --> H[Dashboard]
    G -->|When configured| I[Alerts]
```

## When the record arrives late

```mermaid
sequenceDiagram
    participant A as Agent
    participant V as Crogent
    participant S as Shop
    A->>V: Report confirmed order
    V-->>A: Return run ID
    V->>S: Look up order and status
    S-->>V: No matching order
    V->>V: Record failed check
    Note over V,S: The shop finishes saving the order
    V->>S: Recheck the same reference
    S-->>V: Confirmed
    V->>V: Record updated result
```

A run ID acknowledges receipt. Read the run status before drawing conclusions. A failed check identifies a discrepancy at the time of inspection. A pending result needs more time. An error means the evidence was unavailable or inconclusive.

For systems with known write delays, consider the SDK's `check_after` option. Recheck the reference before deciding whether another action is appropriate.

[Integration guide](integrations.md) · [Alert history](https://crogent.codela.in/product/alerts)
