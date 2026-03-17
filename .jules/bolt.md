## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.

## 2024-05-20 - [API Pagination Termination]
**Learning:** When paginating GitHub API endpoints, relying on an empty array (`[]`) to terminate the loop always causes one redundant API request.
**Action:** Check the `Link` header (e.g., `"next" in response.links` using `requests`) to break early and prevent the extra network request, saving time and rate limits.
