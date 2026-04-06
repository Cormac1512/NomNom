## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.
## 2024-04-06 - [API Pagination Optimization]
**Learning:** Requesting past the last page until an empty response is received incurs a redundant API call overhead. GitHub's API responses include `Link` headers (`response.links` in `requests`) which provide pagination state.
**Action:** Always check `if 'next' not in response.links:` to safely terminate pagination loops without making an unnecessary request for an empty page.
