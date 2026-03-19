## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.

## 2025-03-19 - [Optimize GitHub API Pagination]
**Learning:** For Python scripts that paginate API endpoints by fetching successive pages until an empty list is returned, an unnecessary final API request is made. When using the GitHub API, checking the `Link` header (`response.links.get("next")`) avoids this redundant request and strictly pulls available data.
**Action:** Use the `Link` header instead of an infinite `while` loop that depends on receiving an empty result to break. This avoids unnecessary network overhead and strictly respects API structure.
