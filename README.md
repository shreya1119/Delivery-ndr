# Dellivery NDR rescue
Live: https://delivery-ndr-shreya.onrender.com

## Setup
Python 3.10+, no dependencies. Set the variables in .env.example, then run:
python3 app.py
Tests: python3 test.py
Eval: python3 eval.py sample_conversations.jsonl

## Test login
Ops console token: demo-desk-2026

## Feature status
- Tested live: TMS polling, console, re-attempt write-back, eval start hook
- Tested only locally with a fake TMS: address, prepaid, RTO, opt-out
- Built, not tested: human takeover, reminder
- Not built: per-brand settings, voice calls

## AI usage log
Claude (Anthropic) wrote the code and documents. I uploaded, configured, deployed and tested the app.
