# Architecture

TMS sandbox -> app.py (poller) -> agent.py -> customer chat
customer reply -> agent.py -> tms.py -> TMS write-back
ops console (ui.html) <-> app.py <-> SQLite

## Parts
- app.py: web server, test hooks, console APIs, storage, timeline, polling (every 5 minutes, 50 shipments) and reminders.
- agent.py: rule-based language and intent detection, pincode check, confirmation before writing.
- tms.py: rate limit (28/min), retries with backoff, pagination, Idempotency-Key.
- ui.html: ops console and customer chat.
- eval.py, test.py: sample-conversation accuracy and safety tests.

## Decisions
- Rules instead of an LLM: no customer data sent to a third-party AI, no invented promises. Unusual phrasing goes to the desk.
- One lock and SQLite: simple, but limited throughput.
- After a booking, further changes go to a person, to avoid double booking.

## Limits
- Free hosting can sleep and lose data.
- The TMS webhook is not used; polling only.
- No per-brand settings or voice calls.
