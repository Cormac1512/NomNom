## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.

## 2024-05-16 - [GitHub API Pagination Optimization]
**Learning:** Relying on empty page responses for GitHub API pagination triggers an unnecessary request, increasing latency.
**Action:** Always check `response.links` for the 'next' relation to avoid requesting terminal empty pages.
