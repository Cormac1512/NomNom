## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.

## 2026-04-01 - [API Pagination Request Avoidance]
**Learning:** When using explicit `page` loop counters for GitHub API pagination, an extra redundant request is fired to an empty page at the end of results, needlessly eating up the rate limit (60 requests/hr unauthenticated) and increasing runtime.
**Action:** Leverage the `Link` header via `response.links` to check for the `"next"` relation to terminate pagination exactly when results stop, preventing the unnecessary API hit.
