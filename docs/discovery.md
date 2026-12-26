Discovery · MD
Discovery note: NDR rescue pilot

Users. NDR desk (40 people, Gurugram) using the console; end customers on chat (English, Hinglish, Hindi, Tamil); the ops head reading outcomes.

Today. About 18% of COD shipments fail first attempt. The desk calls from a spreadsheet, reaches about 35%, often after the return is already marked. Each RTO costs ₹150 to ₹200.

Success metrics (4 weeks, pilot brands)

Metric	Baseline	Target
RTO rate	31%	below 24%
Re-attempt success (delivered / booked)	measure in week 1	above 70%
Median time to resolve	measure in week 1	under 2 hours
First message after failed attempt	not measured	within 30 minutes

Scope. Poll TMS NDRs, chat in four languages, re-attempt / address / prepaid / RTO / opt-out, one reminder, human takeover, per-shipment timeline.

Non-scope. Real WhatsApp, voice calls, per-brand configuration, free-form LLM chat, changing a booking automatically (a person does it).

Decision: rules, not an LLM. No customer data goes to a third party, no invented promises, no model cost. Trade-off: unusual phrasing is not understood and goes to the desk.

Risks

Sample conversations are templated, so eval accuracy overstates real accuracy.
A lost write response: the same Idempotency-Key is retried. If all retries fail, a person checks the TMS before acting.
Slow TMS and one global lock limit throughput; fine for a pilot, not for full volume.
"Rescued" means booked, not delivered. Delivery status must be joined later.
A full poll shares the 30/min limit with write-backs.
Customer chat links are unguessable but not authenticated.
