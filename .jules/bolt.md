## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.

## 2025-03-21 - [API Pagination Optimization]
**Learning:** When fetching paginated data from the GitHub API using `requests`, checking for an empty page response to break the loop forces one extra, redundant HTTP request. The GitHub API provides `Link` headers (`rel="next"`) to indicate if there are more pages.
**Action:** Always check `if "next" not in response.links` to exit loops early, saving unnecessary API calls and execution time while reducing rate limit usage.
