# Level 4: Roadmap menu (pick one, 200 XP)

Each feature needs tests, updated docs, and a short demo. Acceptance criteria below are the minimum.

1. **Data lifecycle and DSAR export.** `GET /v2/export-user-data` (token required) returns every lead, message and project for the caller. `POST /v2/delete-user-data` soft-deletes them with a `deleted_at` stamp, and every read path ignores them. Keep an audit trail.
2. **Split lead-form config from lead records.** Two collections, a migration function that moves old documents, and a rollback. No contract change.
3. **Usage dashboard endpoint.** `GET /v2/usage/daily` returns tokens per project per day with a date range. One query, not one per project.
4. **Rate limiting and auth hardening for public routes.** A per-client limit on `add-lead` and `chat` with a 429, and a clear policy for which routes are public.
5. **Local small-model fallback for answers.** A `answer(question, context)` function that calls a local model through an adapter interface, with a canned fallback if the model is missing or slow. The adapter is testable with a fake model. No network calls.

Pick the item, then write a half-page plan in `submission/FEATURE.md` and ask an evaluator to confirm it.
