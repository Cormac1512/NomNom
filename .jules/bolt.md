## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.

## 2024-08-01 - [GitHub API Pagination Optimization]
**Learning:** When paginating through the GitHub API using an infinite loop until an empty page is returned, it results in a redundant, empty API request. This counts against rate limits and wastes execution time.
**Action:** Inspect `response.links` for the 'next' relation to determine if there are more pages, effectively eliminating the final empty request and optimizing pagination.
