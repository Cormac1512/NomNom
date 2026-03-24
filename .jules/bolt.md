## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.

## 2024-05-16 - [API Pagination Optimization]
**Learning:** When interacting with the GitHub API in Python scripts, you can check `response.links` for the 'next' relation. Paginating until an empty list is returned incurs an extra, unnecessary API request.
**Action:** Always check `response.links` to optimize pagination and avoid redundant requests for empty pages.
