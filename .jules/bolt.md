## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.

## 2026-04-10 - API Pagination Next Link
**Learning:** Checking `response.links` for the 'next' relation when paginating an API avoids an unnecessary redundant HTTP request that returns an empty page.
**Action:** Always check `response.links` for 'next' to terminate pagination loops optimally.
