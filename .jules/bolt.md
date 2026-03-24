## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.

## 2024-05-15 - [API Pagination Optimization]
**Learning:** For GitHub API pagination, requesting pages sequentially until an empty array is returned results in one redundant API call.
**Action:** Use `response.links.get("next", {}).get("url")` to determine if a next page exists. This eliminates the redundant final API call, reducing API rate limit consumption and execution time.
