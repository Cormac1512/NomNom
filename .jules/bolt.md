## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.
## 2024-05-16 - [API Pagination Request Optimization]
**Learning:** When paginating GitHub API endpoints, manually incrementing the page index and querying until an empty response is returned wastes one API request. Checking `response.links.get("next")` avoids this redundant request and improves performance.
**Action:** Use `response.links` for pagination traversal instead of manually incrementing indexes.
