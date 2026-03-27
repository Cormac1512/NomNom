## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.

## 2024-10-27 - [GitHub API Pagination Optimization]
**Learning:** When paginating GitHub API endpoints, relying on empty responses to terminate loops incurs an extra, unnecessary request. GitHub includes link headers (`response.links`) that indicate if a 'next' page exists.
**Action:** Check `response.links` for the 'next' relation to optimize pagination and avoid redundant requests for empty pages.
