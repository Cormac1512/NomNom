## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.

## 2026-04-11 - [GitHub API Pagination Optimization]
**Learning:** When paginating GitHub API responses, continuing until an empty page is returned incurs a redundant, wasteful API request.
**Action:** Check the 'next' relation in `response.links` to break early and save an API call.
