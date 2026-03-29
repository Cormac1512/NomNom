## 2024-05-15 - [API Polling Optimization]
**Learning:** For Python scripts that paginate API endpoints, creating a new `requests.get` connection inside a loop incurs significant overhead from TCP/TLS handshakes for every request.
**Action:** Use a `requests.Session()` context block to reuse connections, which often halves the execution time depending on latency and page counts.

## 2025-02-28 - [API Link Check Optimization]
**Learning:** For Python scripts paginating GitHub APIs, looping until an empty page is returned incurs an unnecessary network request at the end of pagination.
**Action:** Use `if "next" not in response.links:` to avoid requesting the final empty page and optimize API limits and time.
