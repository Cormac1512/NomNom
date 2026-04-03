## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.
## 2024-05-15 - [API Pagination Edge Case Optimization]
**Learning:** For Python scripts that paginate API endpoints, iterating blindly until an empty page is returned incurs an unnecessary request, which counts against rate limits and adds latency.
**Action:** Always check `response.links` for the 'next' relation to determine if there are more pages, avoiding the redundant request. Additionally, utilize `params` in `requests.get` to construct cleaner query strings rather than long f-strings, to better adhere to line length limits.
