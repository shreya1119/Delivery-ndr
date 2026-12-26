# Dellivery NDR rescue
Python 3.10+, no dependencies.

    CONSOLE_TOKEN=choose-one EVAL_HOOKS=1 TMS_KEY=your-sandbox-key python3 app.py
    python3 test.py
    python3 eval.py sample_conversations.jsonl

Console: `/` (asks for the token). Customer chat: `/?chat=<id>` (link shown in the console).
Env: `PORT`, `DB` (put on a persistent disk), `REMIND_AFTER` seconds, `PILOT_LIMIT`.
Flow: TMS -> app.py (poll, reminders) -> agent.py (rules) -> tms.py (limit, retry, idempotency) -> TMS.
Cost per rescue = (hosting + messaging cost) / rescued shipments. Model cost is zero.
