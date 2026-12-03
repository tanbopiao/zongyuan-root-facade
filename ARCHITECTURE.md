# Architecture notes

These notes describe the design shape, not the implementation. Where a mechanism is not yet released, it says so.

## The problem we design against

Three failure modes repeat across agent deployments:

1. **Unprovable action.** The agent acts; afterwards nobody can reconstruct why, with what evidence, and under whose authority.
2. **Overwriting memory.** A vector store "remembers" by replacing earlier state, so disagreement and revision disappear from the record.
3. **Coordination by chat.** Multi-agent systems pass messages with no contract, no capability negotiation and no receipt — which is fine for a demo and unusable for an organisation.

## Layer model

```mermaid
graph LR
    subgraph L1["L1 · Normative"]
      N1["Constitution<br/>(invariants)"]
      N2["Axioms"]
      N3["Laws / thresholds"]
      N4["Rules / operational gates"]
    end
    subgraph L2["L2 · Truth"]
      T1["Evidence intake"]
      T2["Distillation<br/>(cross-check, source anchoring)"]
      T3["Drift measurement<br/>(manifold distance)"]
      T4["Conflict recording"]
    end
    subgraph L3["L3 · Order"]
      K1["Knowledge graph<br/>(entities, relations)"]
      K2["Causal chains<br/>(trace, intervene, forecast)"]
      K3["Singularity alerts"]
    end
    subgraph L4["L4 · Execution"]
      X1["A2A dispatch"]
      X2["Skill plugins"]
      X3["MCP servers"]
    end
    L1 --> L2 --> L3 --> L4
    T4 -.->|"conflict entry"| LED[("Merkle-DAG ledger")]
    L4 -.->|"receipt entry"| LED
```

**Why the order matters.** Normative rules are not decoration on top of a model; they are the thing that decides whether an output is admissible. Truth distillation runs before ordination, and ordination before execution — so a causal claim cannot be assembled out of fragments that never passed a source check.

## The ledger

The ledger is the only component every layer writes to, and it is append-only by construction.

- Each entry stores a payload hash, the hash of the previous entry, the writer's DID and a timestamp.
- Conflicts are entries too. Two contradictory assertions both persist; the resolution is a third entry that names the winner and the evidence used.
- Snapshots are materialised views over entry ranges, so a node can be restored to a past state without rewriting history.
- Tamper detection is structural: rewrite one entry and every descendant hash stops matching.

**Known costs.** Append-only is not free. Storage grows monotonically; snapshot rebuild is O(entries since last snapshot); concurrent writes need an ordering discipline that we solve by serialising per-writer append with a merge entry. None of this is hidden — it is the price of auditability.

## Federation

A2A nodes advertise capabilities as machine-readable contracts. A dispatch carries the calling node's DID, the requested capability, the acceptance criteria and the deadline; a receipt carries the result, the evidence references and the ledger entry id. Disagreement is a first-class outcome: a rejected receipt produces a conflict entry rather than a retry loop.

## Review discipline

Substantive change does not land directly. It becomes a candidate branch plus a review record; a human adjudicator holds merge rights. Automation can propose, never merge. This is deliberate — the whole point of an auditable kernel is that its own change history obeys the same rule as its agents' actions.

## Status

| Component | State |
|---|---|
| Normative layer + drift/threshold gates | running (internal) |
| Append-only ledger + snapshots | running (internal) |
| A2A gateway + node registration | running, manual review |
| Skill / MCP packaging | running for a subset of capabilities |
| Public release of operator internals | not released |
