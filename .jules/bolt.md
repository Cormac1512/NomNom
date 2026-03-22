## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.

## 2024-05-16 - [Optimize GitHub API Pagination]
**Learning:** Naively paginating GitHub API with `page += 1` until it returns an empty array results in an extra unnecessary HTTP request at the end of every fetch loop, causing redundant latency.
**Action:** Use `response.links` from the `requests` library to check for the 'next' relation in the response headers. This ensures the script stops requesting immediately after the last page, avoiding a wasteful final query.
