## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.

## 2024-05-16 - [API Pagination Optimization]
**Learning:** When fetching paginated resources from GitHub's API, fetching until an empty page is returned results in one redundant API call. Using the `Link` header via `response.links` saves an API request, conserving rate limits and reducing runtime overhead.
**Action:** Check if `'next'` is in `response.links` to conditionally break out of the pagination loop early.
