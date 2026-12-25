# Feature: Rate Limiting and Auth Hardening for Public Routes

## Plan (half a page)

Implement Option 4 with a fixed in-memory rate-limiter policy: allow 10 requests
per 60 seconds per client IP, with separate counters for `POST /v2/add-lead` and
`POST /v2/chat`. A counter key will include both the route and client IP so one
route's usage does not consume the other's allowance. The 60-second window will
be fixed and per key; when the window expires, that key's counter will reset.

The gateway will identify the client IP from the request context used by the test
application, without relying on a caller-supplied forwarded-header convention
unless the application already defines a trusted proxy boundary. Requests that
cannot be associated with a usable client IP will follow an explicit fallback
policy documented before implementation (for example, a test or unknown-client
bucket), rather than accidentally sharing all unknown clients without controls.

Before dispatching the two limited public routes, the gateway or a dedicated
limiter component will check the route/IP counter. Requests within the limit
continue to the existing handler. The 11th request in a 60-second window will
return 429, include `Retry-After` indicating seconds until the window reset, and
return a clear concise error body/detail. Counter cleanup for expired entries
and testable clock/state injection are implementation considerations, not new
runtime dependencies.

Public-route behavior will remain unchanged: `/health`, `GET
/v2/get-data-lead`, `POST /v2/add-lead`, and `POST /v2/chat` remain public.
Protected-route behavior will remain unchanged: `/v2/save-data-f`,
`/v2/fetch-lead-data`, and `/v2/usage` remain authenticated. The implementation
must not weaken protected-route auth or alter existing route contracts except
for the specified 429 responses on `/v2/add-lead` and `/v2/chat`.

Implementation work should be small and behind the existing gateway contract:
add limiter state/checking, connect only the two public routes, preserve
forwarding and handler behavior, and add focused tests. No route contract,
database, or public/protected classification changes are intended.

## How to demo

1. Use a test request context or local gateway harness that supplies a
   stable client IP.
2. Call `POST /v2/add-lead` 10 times for that IP within 60 seconds and confirm
   normal responses.
3. Call it once more and confirm 429 plus a `Retry-After` header.
4. Call `POST /v2/chat` for the same IP and confirm its separate counter starts
   independently and allows 10 requests.
5. Issue requests from a second client IP and confirm it has an independent
   allowance.
6. Wait for the fixed window to reset and confirm the limited route can be used
   again.
7. Call a protected route without a valid token and confirm its existing
   401 behavior remains; verify the public routes' existing public behavior
   remains unchanged.
8. Run the focused limiter tests and contract tests.

## Tests added

Planned tests will cover:

- Each route allows 10 requests per IP in a 60-second fixed window.
- The 11th request for a route/IP pair returns 429.
- The 429 response includes `Retry-After` and a clear error detail.
- `/v2/add-lead` and `/v2/chat` maintain separate counters.
- Different client IPs have independent counters.
- A fixed window resets after 60 seconds.
- Requests within a window preserve existing handler responses.
- Public-route policy remains unchanged.
- Protected routes still require their existing valid-token behavior.
- Missing or unusable client-IP handling follows the documented fallback policy.
- Existing contract tests stay green.

The exact test location and framework will follow the repository's existing
pytest layout. Tests will use injectable or controlled time/state where possible
so they do not depend on real 60-second waits.

## Docs updated

Documentation will be updated to describe:

- The 10-request/60-second fixed-window policy.
- Separate counters for `/v2/add-lead` and `/v2/chat`.
- 429 and `Retry-After` behavior.
- Client-IP identification and the fallback for unavailable or unusable IP
  values.
- In-memory, process-local state and lack of cross-process/distributed
  coordination.
- The public-route and protected-route lists and that auth policy is preserved.

Likely documentation targets are `docs/` route/auth documentation or README-level
API usage notes, plus this feature write-up. No documentation outside the feature
scope will be changed unless required to make the route policy clear.

## Not done

- Distributed or shared rate-limit state across multiple processes or hosts.
- Persistent limiter state across restarts.
- Production-grade proxy, NAT, or forwarded-header trust configuration unless
  the application already provides a suitable boundary.
- Advanced abuse controls such as global limits, account throttling, adaptive
  limits, or bot scoring.
- Sliding-window or token-bucket semantics; the planned limiter uses fixed
  60-second windows.
- Any change to protected-route authorization or existing public-route
  classification.
- Full implementation and verification are not claimed here; this file records
  the plan only.
