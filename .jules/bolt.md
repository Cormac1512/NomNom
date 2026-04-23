## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.
## 2024-05-16 - [API Pagination Optimization]
**Learning:** Blindly incrementing the page number in GitHub API pagination leads to an unnecessary final request that returns an empty array.
**Action:** Use `response.links` to check for the 'next' relation. This optimizes performance by avoiding the redundant network request at the end of the paginated data.
