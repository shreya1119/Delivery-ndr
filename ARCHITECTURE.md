# Architecture

```mermaid
flowchart LR
  TMS -->|poll NDRs| App[app.py]
  Customer <--> App
  Console <--> App
  App --> Agent[agent.py]
  Agent --> Client[tms.py]
  Client -->|write-back| TMS
  App <--> DB[(SQLite)]
```

## Data model
One SQLite table, c(id, data). data is JSON: ndr, awb, brand, reason, city, lang, status, phone hash, TMS key, timeline, outcome, created, resolved.

## Trade-offs
- Rules, not an LLM: private and predictable, but misses unusual phrasing.
- SQLite and one lock: simple, but low throughput.
- Polling, not webhooks: reliable, but slower.
- Changes after booking go to a person, to avoid double booking.
- Free hosting can sleep and lose data.
